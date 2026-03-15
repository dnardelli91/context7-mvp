"""
File loader - discovers and loads code files from the filesystem
"""
import os
from pathlib import Path
from typing import List, Optional


# File extensions to include
CODE_EXTENSIONS = {
    '.py', '.js', '.ts', '.jsx', '.tsx',
    '.go', '.rs', '.java', '.c', '.cpp', '.h', '.hpp',
    '.rb', '.php', '.swift', '.kt', '.scala',
    '.json', '.yaml', '.yml', '.toml',
    '.md', '.txt', '.sh', '.bash'
}

# Default gitignore patterns
DEFAULT_IGNORE = {
    '.git', '.gitignore', 'node_modules', '__pycache__',
    '.venv', 'venv', 'env', '.env',
    'dist', 'build', '.next', '.nuxt',
    '.DS_Store', '.idea', '.vscode',
    '*.pyc', '*.pyo', '*.so', '*.egg',
    '*.log', '*.lock', 'package-lock.json',
}


class FileLoader:
    def __init__(self, max_files: int = 10, ignore_patterns: Optional[set] = None):
        self.max_files = max_files
        self.ignore_patterns = ignore_patterns or DEFAULT_IGNORE
    
    def is_ignored(self, path: Path) -> bool:
        """Check if path should be ignored"""
        parts = path.parts
        for pattern in self.ignore_patterns:
            if pattern in parts:
                return True
        return False
    
    def is_code_file(self, path: Path) -> bool:
        """Check if file is a code file"""
        return path.suffix in CODE_EXTENSIONS
    
    def find_files(self, directory: Path) -> List[Path]:
        """Recursively find all code files in directory"""
        files = []
        
        if not directory.is_dir():
            return [directory] if self.is_code_file(directory) else []
        
        for root, dirs, filenames in os.walk(directory):
            # Skip ignored directories
            dirs[:] = [d for d in dirs if d not in self.ignore_patterns]
            
            root_path = Path(root)
            for filename in filenames:
                file_path = root_path / filename
                if self.is_code_file(file_path) and not self.is_ignored(file_path):
                    files.append(file_path)
                    
                    if len(files) >= self.max_files:
                        return files
        
        return files
    
    def load(self, path: str) -> str:
        """Load content from file or directory"""
        p = Path(path)
        
        if not p.exists():
            raise FileNotFoundError(f"Path not found: {path}")
        
        if p.is_file():
            return self._read_file(p)
        
        # It's a directory - find and load files
        files = self.find_files(p)
        
        if not files:
            return f"# No code files found in {path}"
        
        contents = []
        for f in files:
            try:
                content = self._read_file(f)
                rel_path = f.relative_to(p) if p.is_dir() else f
                contents.append(f"// File: {rel_path}\n{content}")
            except Exception as e:
                contents.append(f"// File: {f} - Error reading: {e}")
        
        return "\n\n".join(contents)
    
    def _read_file(self, path: Path) -> str:
        """Read file content with encoding handling"""
        encodings = ['utf-8', 'latin-1', 'cp1252']
        
        for encoding in encodings:
            try:
                return path.read_text(encoding=encoding)
            except UnicodeDecodeError:
                continue
        
        # Fallback: read as binary and decode
        return path.read_bytes().decode('utf-8', errors='replace')
