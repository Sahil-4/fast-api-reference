from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()  # This tells Swagger to show the Authorize button


def get_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Expected:
    Authorization: Bearer SECRET123
    """
    token = credentials.credentials  # Extract token part only

    if token != "SECRET123":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token"
        )

    return token
