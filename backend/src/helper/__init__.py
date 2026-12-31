from typing import Annotated, TypedDict

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import decode

scheme = HTTPBearer()


class UserType(TypedDict):
    id: int
    email: str


def is_auth(credentails: Annotated[HTTPAuthorizationCredentials, Depends(scheme)]):
    token = credentails.credentials

    user_dict = decode(token, "secret", "HS256")

    return user_dict


AuthenticatedUser = Annotated[UserType, Depends(is_auth)]
