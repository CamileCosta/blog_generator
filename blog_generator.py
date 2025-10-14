import openai
from dotenv import dotenv_values

config = dotenv_values(".env")
openai.api_key = config['API_KEY']


def generate_blog(paragraph_topic): # Will be used to generate the paragraph
    response = openai.Completion.create(
        model = 'gpt-3.5-turbo-instruct', # Get the model we want to use
        prompt = 'Write a paragraph about the following topic. ' + paragraph_topic, # We are instructing GPT-3 to Write a paragraph about the following topic. GPT-3 will try its best to follow this instruction and return us a paragraph.
        max_tokens = 400, # The token number decides how long the response is going to be
        temperature = 0.3 # Temperature determines the randomness of a response. A higher temperature will produce a more creative response, while a lower temperature will produce a more well-defined response.
    )

    retrieve_blog = response.choices[0].text # We can access the value in the text field

    return retrieve_blog # We return retrieve_blog variable which holds the paragraph.

keep_writing = True

while keep_writing:
  answer = input('Write a paragraph? Y for yes, anything else for no. ')
  if answer == 'Y':
    paragraph_topic = input('What should this paragraph talk about? ')
    print(generate_blog(paragraph_topic))
  else:
    keep_writing = False