from setuptools import setup, find_packages

setup(
    name="backend",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "fastapi==0.115.0",
        "uvicorn[standard]==0.32.0",
        "sqlmodel==0.0.22",
        "pydantic[email]==2.10.3",
        "passlib[bcrypt]==1.7.4",
        "python-jose[cryptography]==3.3.0",
        "python-multipart==0.0.20",
        "psycopg2-binary==2.9.10",
        "python-dotenv==1.0.1",
    ],
    python_requires=">=3.8",
)