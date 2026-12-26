from pydantic import BaseModel, ConfigDict, Field,EmailStr
from datetime import datetime 



# What the admin sends to add or edit a service (no id)
class ServiceCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1)
    is_featured: bool = False


# What the API sends back (with the id)
class ServiceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    is_featured: bool

# What the admin sends to edit the website content
class ContentUpdate(BaseModel):
    home_heading: str = Field(min_length=1, max_length=255)
    home_intro: str = Field(min_length=1)
    about_text: str = Field(min_length=1)


# What the API sends back
class ContentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    home_heading: str
    home_intro: str
    about_text: str

# What the visitor sends from the contact form
class MessageCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    message: str = Field(min_length=1)


# What the API sends back to the admin
class MessageOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    message: str
    created_at: datetime

# What the user sends to sign up
class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


# What the API sends back about a user 
class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    bio: str | None
    role: str
    is_active: bool
    has_password: bool
    created_at: datetime

# What the admin sends to invite someone (no password)
class UserInvite(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr

# What the invited user sends from the invite link
class SetPassword(BaseModel):
    token: str
    password: str = Field(min_length=8, max_length=128)

class UserUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    bio: str | None = Field(default=None, max_length=1000)

class PasswordChange(BaseModel):
    current_password: str
    new_password: str = Field(min_length=8, max_length=128)

class UserStatusUpdate(BaseModel):
    is_active: bool

class OverviewOut(BaseModel):
    users: int
    active_users: int
    admins: int
    services: int
    messages: int

# What the API sends back after login
class Token(BaseModel):
    access_token: str
    token_type: str