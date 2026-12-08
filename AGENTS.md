# Application Autofill skills

Keep the two skill packages portable. Each package includes its own copy of the input validator. Make matching parser changes in both copies and run the tests.

Use the synthetic [example workflow](examples/README.md) and [verification guide](tests/README.md) when changing behavior. Include synthetic examples in public reports and keep real form data private. Maintain the generated README through [.github/readme-layout.json](.github/readme-layout.json). The shipped skills only process supplied files and print Markdown. The separate hosted workflow described in [the connection guide](connector/README.md) supports LinkedIn Easy Apply.
