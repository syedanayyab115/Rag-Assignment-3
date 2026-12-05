from pathlib import Path

from rag import get_collection, get_model

DATA_DIR = Path(__file__).resolve().parent / "data"


def split_text(text, size=150, overlap=20):
    words = text.split()
    for start in range(0, len(words), size - overlap):
        yield " ".join(words[start:start + size])
        if start + size >= len(words):
            break


def main():
    collection = get_collection()
    model = get_model()
    total = 0
    for path in sorted(DATA_DIR.glob("*.txt")):
        chunks = list(split_text(path.read_text(encoding="utf-8")))
        if not chunks:
            continue
        for index, (chunk, vector) in enumerate(zip(chunks, model.encode(chunks))):
            chunk_id = f"{path.name}:{index}"
            collection.replace_one(
                {"_id": chunk_id},
                {"_id": chunk_id, "text": chunk, "source": path.name, "$vector": vector.tolist()},
                upsert=True,
            )
            total += 1
        print(f"{path.name} - {len(chunks)} chunk(s)")
    print(f"Done. Stored or refreshed {total} chunk(s).")


if __name__ == "__main__":
    main()
