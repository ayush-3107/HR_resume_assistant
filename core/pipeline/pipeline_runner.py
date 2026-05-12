from core.pipeline.process_jd import (
    process_jd
)

from core.pipeline.process_resumes import (
    process_resumes
)

from core.pipeline.generate_profiles import (
    generate_profiles
)

from core.pipeline.generate_embeddings import (
    generate_all_embeddings
)

from core.pipeline.compute_scores import (
    compute_all_scores
)



def run_complete_pipeline(
    jd_path,
    resume_paths
):

    process_jd(jd_path)

    process_resumes(resume_paths)

    generate_profiles()

    generate_all_embeddings()

    compute_all_scores()

    return True