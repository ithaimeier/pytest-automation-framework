"""
Pydantic models describing the JSONPlaceholder resources the tests check.

Models are strict (no type coercion, so "1" is not accepted as an int) and
forbid unknown fields, so a test fails when the API adds, drops or retypes
a field.
"""
from pydantic import BaseModel, ConfigDict


class StrictModel(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")


class Post(StrictModel):
    userId: int
    id: int
    title: str
    body: str


class Comment(StrictModel):
    postId: int
    id: int
    name: str
    email: str
    body: str


class Geo(StrictModel):
    lat: str
    lng: str


class Address(StrictModel):
    street: str
    suite: str
    city: str
    zipcode: str
    geo: Geo


class Company(StrictModel):
    name: str
    catchPhrase: str
    bs: str


class User(StrictModel):
    id: int
    name: str
    username: str
    email: str
    address: Address
    phone: str
    website: str
    company: Company
