import csv
import argparse
from jinja2 import Environment, FileSystemLoader


FILENAME = 'PersonalPOIs'


def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(
        description='Render SpeedCam CSV data to a gpx POI file.')
    parser.add_argument('csvfile', help='Path to the CSV file')
    args = parser.parse_args()

    # Read CSV into a list of dicts
    with open(args.csvfile, newline='') as f:
        reader = csv.DictReader(f)
        data = list(reader)

    # Set up Jinja2 environment and load template
    env = Environment(loader=FileSystemLoader('.'))
    template = env.get_template(f'{FILENAME}.j2')

    # Render template with CSV data
    output = template.render(rows=data)

    # Print or save the rendered output
    with open(f'{FILENAME}.gpx', "w", newline='\n') as f:
        f.write(output)


if __name__ == "__main__":
    main()
