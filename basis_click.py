import click

@click.group()
def cli():
    pass
@cli.command()
@click.argument("getal",type=int)
@click.option("--rate",type=float)

def convert(getal,rate):
    click.echo(getal*rate)

if __name__=="__main__":
    cli()