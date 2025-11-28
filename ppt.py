import pptx
from pptx.enum.shapes import MSO_SHAPE_TYPE
from PIL import Image
import io


# Function to extract text from slides
def extract_text_from_slides(presentation):
    text = []
    slide_chunks=[]
    docs: List[Document] = []
    slide_index=1
    
    for slide in presentation.slides:
        slide_text = ""
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text.append(shape.text)
                slide_text+=" "+shape.text
            elif shape.shape_type == MSO_SHAPE_TYPE.GROUP:
                for s in shape.shapes:
                    if hasattr(s, "text"):
                        text.append(s.text)
                        slide_text+=" "+ s.text
            elif shape.shape_type == MSO_SHAPE_TYPE.TABLE:
                for row in shape.table.rows:
                    row_text=""
                    for cell in row.cells:
                        text.append(cell.text)
                        row_text+=" "+cell.text
                        
                    slide_text+=row_text+"\n"
        
        metadata = {"source": os.path.abspath("myppt"), "slide_index": slide_index}
        slide_index+=1
        # slide_chunks.append(slide_text)
        docs.append(Document(page_content=slide_text, metadata=metadata))
        
    return docs

ppt_path="MLL.pptx"
presentation = pptx.Presentation(ppt_path)

docs = extract_text_from_slides(presentation)
print(docs)