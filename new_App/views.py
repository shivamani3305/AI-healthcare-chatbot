from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from pypdf import PdfReader
import uuid

from .embeddings import generate_embeddings
from .chroma_client import collection


@csrf_exempt
def upload_pdf(request):
    if request.method != "POST":
        return JsonResponse(
            {"error": "Only POST method allowed"},
            status=405
        )

    file = request.FILES.get("file")

    if not file:
        return JsonResponse(
            {"error": "PDF file is required"},
            status=400
        )

    if not file.name.lower().endswith(".pdf"):
        return JsonResponse(
            {"error": "Uploaded file must be a PDF"},
            status=400
        )

    try:
        reader = PdfReader(file)

        documents = []
        metadatas = []
        ids = []

        for page_number, page in enumerate(reader.pages):
            text = page.extract_text()

            if not text or not text.strip():
                continue

            documents.append(text)
            metadatas.append({
                "page_number": page_number + 1,
                "source_file": file.name
            })
            ids.append(str(uuid.uuid4()))

        if not documents:
            return JsonResponse(
                {"error": "No readable text found in PDF"},
                status=400
            )

        # Generate embeddings
        embeddings = generate_embeddings(documents)

        # Store in ChromaDB
        collection.add(
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )

        return JsonResponse({
            "message": "PDF successfully pushed to ChromaDB",
            "pages_ingested": len(documents)
        })

    except Exception as e:
        import traceback
        with open("error_log.txt", "w") as log:
            log.write(str(e) + "\n" + traceback.format_exc())
            
        return JsonResponse(
            {"error": str(e)},
            status=500
        )

@csrf_exempt
def greet(request):
    return JsonResponse({"message": "Hello, World!"})