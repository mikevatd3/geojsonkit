import ijson
import click


@click.command()
@click.argument('file', type=click.Path(exists=True))
def main(file):
    """Print field names from first feature in a GeoJSON file."""
    with open(file, 'rb') as f:
        props = next(ijson.items(f, 'features.item.properties'))
        for k in props.keys():
            click.echo(k)


if __name__ == '__main__':
    main()
