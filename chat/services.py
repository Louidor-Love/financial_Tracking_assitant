from app.settings import SECRET_KEY
from langchain_core.documents import Document

def create_document(queryset):

    documents = []

    for data in queryset:
        document = Document(
            page_content=f"""
                Producto: {data.name}
                Descripción: {data.description}
                Categoría: {data.type}
                Precio: {data.price}
                Cantidad: {data.quantity}
            """,
            metadata={
                "source": "Product",
                "user_id": data.user_id,
                "record_id": data.id,
                "record_type": "product"
            }
        )

        documents.append(document)

    return documents