def create_cv(
    name: str,
    education: str,
    skills: str,
    experience: str,
    projects: str,
    target_job: str
) -> str:

    return f"""
# {name}

## Target Role
{target_job}

## Professional Summary
Data professional with experience in Data Science,
Machine Learning, and AI-powered software development.
Focused on building practical and intelligent solutions.

## Education
{education}

## Technical Skills
{skills}

## Experience
{experience}

## Projects
{projects}
""".strip()


def improve_cv_section(section: str, content: str) -> str:

    return f"""
## Improved {section}

{content}

### Improvement Focus
- Clear professional language
- Concise presentation
- Recruiter-friendly wording
- Stronger impact and relevance
""".strip()


def analyze_job_match(skills: str, target_job: str) -> str:

    return f"""
# Job Match Analysis

Target Job:
{target_job}

Candidate Skills:
{skills}

## Recommended Approach

1. Highlight skills directly related to {target_job}.
2. Emphasize relevant project experience.
3. Include measurable achievements where possible.
4. Add missing technical skills relevant to the target role.
""".strip()


def recommend_skills(target_job: str) -> str:

    common_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Data Analysis",
        "APIs",
        "Git/GitHub",
        "Problem Solving"
    ]

    return f"""
# Recommended Skills

Target Role:
{target_job}

Recommended Skills:
{", ".join(common_skills)}
""".strip()