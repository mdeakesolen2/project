# Minecraft Log Inspector

A small, dependency-free command-line tool that summarizes a Minecraft server log.

It counts `INFO`, `WARN`, and `ERROR`/`SEVERE` messages, lists frequently mentioned plugin tags, and prints a few warning/error examples.

## Requirements

- Python 3.9 or newer
- No third-party runtime dependencies

## Install

From the project directory:

```bash
python -m pip install .
```

## Usage

```bash
mc-log-inspector path/to/logs/latest.log
```

Show up to 10 warning/error examples:

```bash
mc-log-inspector logs/latest.log --examples 10
```

You can also run it without installing:

```bash
python -m mc_log_inspector.cli logs/latest.log
```

## Development

Run the tests:

```bash
python -m unittest discover -s tests
```

## Limitations

Minecraft server log formats vary between server software and versions. Plugin tags are detected using square-bracket prefixes, so the plugin list is an estimate rather than a guaranteed identification.

## Contributing

Issues and pull requests are welcome. Please include a short description of the problem and, when possible, a small sanitized log sample.

## License

MIT. See [LICENSE](LICENSE).
