# Fake AWS configuration for secret scanning tests

AWS_ACCESS_KEY_ID = "AKIATESTLEAK000000"
AWS_SECRET_ACCESS_KEY = "ThisIsAFakeAwsSecretKeyUsedOnlyForTesting"
AWS_REGION = "eu-west-1"

def connect_to_aws():
    print("Connecting to AWS with fake credentials...")
``