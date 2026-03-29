#the work from the AI models
#TODO: this is a mock worker, we will replace it with the real worker that calls the AI models in the future
def mock_worker_generate_response(message):

    print("Speaking to the AI model with message: " + message)

    return "This is a mock response from the AI model."