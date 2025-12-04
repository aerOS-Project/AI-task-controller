import os
from dotenv import load_dotenv

load_dotenv()

def test_env_setup():
    assert os.environ['HOST'] == '0.0.0.0'
    assert os.environ['PORT'] == '5000'
    assert os.environ['DB_PORT'] == '27017'
    assert os.environ['SERVER_PORT'] == '5002'
    assert os.environ['DB_ADDRESS'] == 'testmongodb'