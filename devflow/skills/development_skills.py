"""
Development skills for the Developer agent.
"""

from __future__ import annotations

from pydantic import BaseModel


class CodeArtifact(BaseModel):
    filename: str
    language: str
    content: str
    description: str


class CodebaseSearchResult(BaseModel):
    query: str
    matches: list[str]


def write_code(task_description: str, language: str = "python") -> CodeArtifact:
    """Generate source code for a given task description.

    Args:
        task_description: Human-readable description of what the code should do.
        language: Target programming language (default: ``"python"``).

    Returns:
        A :class:`CodeArtifact` containing the generated source code.
    """
    filename_map: dict[str, str] = {
        "python": "solution.py",
        "typescript": "solution.ts",
        "javascript": "solution.js",
        "go": "solution.go",
        "java": "Solution.java",
    }
    filename = filename_map.get(language.lower(), f"solution.{language.lower()}")

    # Placeholder implementation — a real skill would invoke an LLM coding tool.
    content = (
        f"# Auto-generated code for: {task_description}\n"
        f"# Language: {language}\n\n"
        "def main():\n"
        "    # TODO: implement\n"
        "    pass\n\n\n"
        'if __name__ == "__main__":\n'
        "    main()\n"
    )

    return CodeArtifact(
        filename=filename,
        language=language,
        content=content,
        description=f"Implementation for: {task_description}",
    )


def search_codebase(query: str, file_pattern: str = "**/*.py") -> CodebaseSearchResult:
    """Search the codebase for relevant files or symbols matching *query*.

    Args:
        query: The symbol name, function, or pattern to search for.
        file_pattern: Glob pattern restricting which files to search.

    Returns:
        A :class:`CodebaseSearchResult` with matched file paths.
    """
    # A real implementation would use ripgrep, tree-sitter, or an LSP client.
    return CodebaseSearchResult(
        query=query,
        matches=[
            f"src/core/{query.lower()}.py",
            f"src/utils/{query.lower()}_helper.py",
        ],
    )
