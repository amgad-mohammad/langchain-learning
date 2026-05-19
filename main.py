import ollama

def main():

    # Initialize the Ollama client
    client = ollama.Client(host='http://localhost:11434')

    # Define the conversation
    response = client.chat(
        model='qwen2.5:3b',
        messages=[
            {'role': 'user', 'content': 'Who is the best Egyptian football team in history?'}
        ],
        options={
            'temperature': 0  # Prevents hallucination and random answers
        }
    )

    print(response['message']['content'])


if __name__ == '__main__':
    main()
