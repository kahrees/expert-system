from pydantic import BaseModel, field_validator, Field, HttpUrl


class UserRequest(BaseModel):

    """
    This defines the restriction on user requests to the API. The input must be strings
    and no greater than 700 characters to avoid wasting tokens
    """
    input: str

    @field_validator("input")
    @classmethod
    def validate_answer(cls, value: str) -> str:
        normalized = value.strip()
        if len(normalized) > 700:
            raise ValueError("Please shorten your request")
        return normalized






class SourceCitation(BaseModel):

    """
    Defines how the documents in the vector store are organied and presented.
    """
    document_id: str = Field(..., description="Unique ID of the source document.")
    title: str | None = Field(default=None, description="Title of the source.")
    url: HttpUrl | None = Field(default=None, description="Link to the original source.")
    snippet: str = Field(..., description="Relevant excerpt used to generate the answer.")
    relevance_score: float | None = Field(
        default=None, ge=0.0, le=1.0, description="Similarity or confidence score."
    )



class AppResponse(BaseModel):
    """
    Deines the response given by the API to the user
    """
    output: str
    sources: list[SourceCitation] = Field(
        description="List of documents cited to form the answer.",
    )