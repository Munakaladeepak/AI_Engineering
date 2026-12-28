from pydantic import BaseModel, Field


class User(BaseModel):
    id: int
    name: str = Field(min_lenght=2, max_length=50,
                      description="The user full name", examples=['Alice', 'John'])

    age: int = Field(ge=0, le=120)


user = User(
    id='1',
    name='Alice',
    age='25'
)
print(user)
