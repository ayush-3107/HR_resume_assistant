from core.jd_parser.parser_pipeline import JDParserPipeline

pipeline = JDParserPipeline()

result = pipeline.run(
    "data/uploaded_jd/sample_jd.pdf"
)

print(result)