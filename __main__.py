import typer

app = typer.Typer(
    name="Blaze DB Manager",
    add_completion=True,
    help="The new python database management system.",
)


@app.command(short_help="Adding a new problem.")
def add(prob_source: str):
    pass


if __name__ == "__main__":
    app()
