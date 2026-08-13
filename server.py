from mcp.server.mcpserver import MCPServer

from cv_builder import (
    create_cv,
    improve_cv_section,
    analyze_job_match,
    recommend_skills,
)

mcp = MCPServer("AI CV Builder MCP")


@mcp.tool()
def build_cv(
    name: str,
    education: str,
    skills: str,
    experience: str,
    projects: str,
    target_job: str,
) -> str:
    """Create a professional CV based on candidate information."""

    return create_cv(
        name=name,
        education=education,
        skills=skills,
        experience=experience,
        projects=projects,
        target_job=target_job,
    )


@mcp.tool()
def improve_section(
    section: str,
    content: str,
) -> str:
    """Improve a CV section and make it recruiter-friendly."""

    return improve_cv_section(
        section=section,
        content=content,
    )


@mcp.tool()
def job_match(
    skills: str,
    target_job: str,
) -> str:
    """Analyze candidate skills against a target job."""

    return analyze_job_match(
        skills=skills,
        target_job=target_job,
    )


@mcp.tool()
def skill_recommendations(
    target_job: str,
) -> str:
    """Recommend relevant skills for a target job."""

    return recommend_skills(
        target_job=target_job,
    )


if __name__ == "__main__":
    mcp.run()