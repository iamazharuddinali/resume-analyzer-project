from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = (
    "mysql+pymysql://2dX2SNhgziSerWz.root:40RCBrGLLF0NyWHk@"
    "gateway01.ap-southeast-1.prod.aws.tidbcloud.com:4000/test"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    connect_args={
        "ssl": {
            "ca": "certs/isrgrootx1.pem"
        }
    }
)

SessionLocal = sessionmaker (bind=engine)
Base = declarative_base()