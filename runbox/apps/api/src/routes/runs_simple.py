"""
Simplified runs endpoint that executes code directly without Docker/Celery.
WARNING: This is for demo purposes only. Not secure for production!

To use this instead of the Docker runner:
1. Rename this file to replace routes/runs.py
2. Remove the Celery dependency from the API
"""
import subprocess
import tempfile
import uuid
from datetime import datetime
from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/runs", tags=["runs"])


class FileInput(BaseModel):
    name: str
    content: str


class RunRequest(BaseModel):
    language: str
    files: list[FileInput]
    project_slug: str | None = None
    build_cmd: str | None = None
    run_cmd: str | None = None


class RunResponse(BaseModel):
    id: str
    status: str
    language: str
    output: str
    error: str | None = None


LANGUAGE_COMMANDS = {
    "python": "python3 {file}",
    "node": "node {file}",
    "go": "go run {file}",
    "rust": "rustc {file} -o /tmp/rust_output && /tmp/rust_output",
}


@router.post("", response_model=RunResponse)
async def create_run(request: RunRequest):
    """
    Execute code directly on the server.
    SECURITY WARNING: This runs untrusted code. Only for demos!
    """
    run_id = str(uuid.uuid4())
    
    if request.language not in LANGUAGE_COMMANDS:
        raise HTTPException(status_code=400, detail=f"Unsupported language: {request.language}")
    
    # Create temporary directory for files
    with tempfile.TemporaryDirectory() as tmpdir:
        tmppath = Path(tmpdir)
        
        # Write all files
        main_file = None
        for file in request.files:
            filepath = tmppath / file.name
            filepath.write_text(file.content)
            if file.name.startswith("Main."):
                main_file = filepath
        
        if not main_file:
            return RunResponse(
                id=run_id,
                status="failed",
                language=request.language,
                output="",
                error="No Main file found"
            )
        
        # Determine command
        if request.run_cmd:
            cmd = request.run_cmd
        else:
            cmd = LANGUAGE_COMMANDS[request.language].format(file=main_file.name)
        
        try:
            # Execute with timeout
            result = subprocess.run(
                cmd,
                shell=True,
                cwd=tmppath,
                capture_output=True,
                text=True,
                timeout=10,  # 10 second timeout
            )
            
            output = result.stdout
            if result.returncode != 0:
                output += f"\n{result.stderr}"
                status = "failed"
            else:
                status = "completed"
            
            return RunResponse(
                id=run_id,
                status=status,
                language=request.language,
                output=output or "No output",
                error=result.stderr if result.returncode != 0 else None
            )
            
        except subprocess.TimeoutExpired:
            return RunResponse(
                id=run_id,
                status="failed",
                language=request.language,
                output="",
                error="Execution timeout (10s limit)"
            )
        except Exception as e:
            return RunResponse(
                id=run_id,
                status="failed",
                language=request.language,
                output="",
                error=str(e)
            )


@router.get("/{run_id}", response_model=RunResponse)
async def get_run(run_id: str):
    """Get run details (not implemented in simple version)"""
    raise HTTPException(status_code=404, detail="Run not found")
