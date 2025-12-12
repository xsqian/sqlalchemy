
from kfp import dsl
import mlrun

# Create a Kubeflow Pipelines pipeline
@dsl.pipeline(name="sqlite-workflow")


def pipeline():
    # Run the ingestion function with the new image and params
    project = mlrun.get_current_project()
    ingest = project.run_function(
        "create-an-emplyee-table",
        name="create-an-table",
    )
