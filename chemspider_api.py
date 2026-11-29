from chemspipy import ChemSpider
import os

# RSC https://developer.rsc.org/packages-and-plans

def main():
    try:
        cs = ChemSpider(os.environ['RSC_TOKEN'])
    except KeyError:
        raise Exception('RSC_TOKEN environment variable not set')

    result = cs.search('citric acid')
    result.wait()
    if result.ready():
        print(result)
        comp = result[0]
    print(f'MW: {comp.molecular_weight} g/mol')
    print(f'InChI: {comp.inchi}')
    print(f'InChIKey: {comp.inchikey}')
    print(f'SMILES: {comp.smiles}')
    print(f'Formula: {comp.molecular_formula}')
    if len(comp.image) > 0:
        from PIL import Image
        from io import BytesIO
        im = Image.open(BytesIO(comp.image))
        im.show()
    else:
        print(result.error)

if __name__ == '__main__':
    main()


    