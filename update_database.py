from src.data.importer import MatchImporter

loader = MatchImporter()

print(loader.file)

df = loader.load()

print(df.shape)

print(df.head())