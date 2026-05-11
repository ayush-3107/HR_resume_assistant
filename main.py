from core.jd_parser.parser_pipeline import JDParserPipeline


def main():

    print("\n========== JD PARSING AGENT STARTED ==========\n")

    pipeline = JDParserPipeline()

    result = pipeline.run(
        "data/uploaded_jd/sample_jd.pdf"
    )

    print("\n========== STRUCTURED JD OUTPUT ==========\n")

    print(result)


if __name__ == "__main__":
    main()