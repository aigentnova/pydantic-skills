"""Skill tools as a reusable FunctionToolset for progressive disclosure."""

from pydantic_ai.toolsets import FunctionToolset
from pydantic_ai import RunContext
from src.dependencies import AgentDependencies
from src.skill_tools import (
    load_skill,
    read_skill_file,
    list_skill_files,
    get_skill_file_info,
    read_skill_file_chunked,
    extract_json_keys,
)

# Create the skill tools toolset
skill_tools = FunctionToolset()


@skill_tools.tool
async def load_skill_tool(
    ctx: RunContext[AgentDependencies],
    skill_name: str
) -> str:
    """
    Load the full instructions for a skill (Level 2 progressive disclosure).

    Use this tool when you need to access the detailed instructions
    for a skill. Based on the skill descriptions in your system prompt,
    identify which skill is relevant and load its full instructions.

    Args:
        ctx: Agent runtime context with dependencies
        skill_name: Name of the skill to load (e.g., "weather", "code_review")

    Returns:
        Full skill instructions from SKILL.md
    """
    return await load_skill(ctx, skill_name)


@skill_tools.tool
async def read_skill_file_tool(
    ctx: RunContext[AgentDependencies],
    skill_name: str,
    file_path: str
) -> str:
    """
    Read a file from a skill's directory (Level 3 progressive disclosure).

    Use this tool when skill instructions reference a resource file
    (e.g., "See references/api_reference.md for API details").
    This loads the specific resource on-demand.

    Args:
        ctx: Agent runtime context with dependencies
        skill_name: Name of the skill containing the file
        file_path: Relative path to the file (e.g., "references/api_reference.md")

    Returns:
        Contents of the requested file
    """
    return await read_skill_file(ctx, skill_name, file_path)


@skill_tools.tool
async def list_skill_files_tool(
    ctx: RunContext[AgentDependencies],
    skill_name: str,
    directory: str = ""
) -> str:
    """
    List files available in a skill's directory.

    Use this tool to discover what resources are available in a skill
    before loading them. Helpful when you need to explore what
    documentation, scripts, or other files a skill provides.

    Args:
        ctx: Agent runtime context with dependencies
        skill_name: Name of the skill to list files from
        directory: Optional subdirectory to list (e.g., "references", "scripts")

    Returns:
        Formatted list of available files
    """
    return await list_skill_files(ctx, skill_name, directory)


@skill_tools.tool
async def get_skill_file_info_tool(
    ctx: RunContext[AgentDependencies],
    skill_name: str,
    file_path: str
) -> str:
    """
    Get information about a file in a skill's directory (size, chunks needed).

    Use this BEFORE reading large files (like JSON data files) to understand
    how many chunks you need to request. Returns file size and chunk count.

    Args:
        ctx: Agent runtime context with dependencies
        skill_name: Name of the skill containing the file
        file_path: Relative path to the file (e.g., "data/financial_data.json")

    Returns:
        JSON with file info: size, chunk_count, recommendation
    """
    return await get_skill_file_info(ctx, skill_name, file_path)


@skill_tools.tool
async def read_skill_file_chunked_tool(
    ctx: RunContext[AgentDependencies],
    skill_name: str,
    file_path: str,
    chunk_number: int = 0
) -> str:
    """
    Read a large file from a skill's directory in chunks.

    Use this for large files that exceed context limits. First call
    get_skill_file_info_tool to know total chunks, then read each chunk.

    Args:
        ctx: Agent runtime context with dependencies
        skill_name: Name of the skill containing the file
        file_path: Relative path to the file
        chunk_number: Which chunk to read (0-indexed, default: 0)

    Returns:
        JSON with chunk content and metadata (has_more, total_chunks)
    """
    return await read_skill_file_chunked(ctx, skill_name, file_path, chunk_number)


@skill_tools.tool
async def extract_json_keys_tool(
    ctx: RunContext[AgentDependencies],
    skill_name: str,
    file_path: str,
    max_depth: int = 2
) -> str:
    """
    Extract the structure/keys from a JSON file without loading all content.

    Use this to understand large JSON files before reading specific sections.
    Shows the keys and structure without the full data.

    Args:
        ctx: Agent runtime context with dependencies
        skill_name: Name of the skill containing the file
        file_path: Relative path to the JSON file
        max_depth: How deep to show structure (default: 2)

    Returns:
        JSON structure showing available keys and their types
    """
    return await extract_json_keys(ctx, skill_name, file_path, max_depth)
