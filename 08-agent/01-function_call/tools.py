import json
from zoneinfo import available_timezones

import requests

tools = [
    {
        "type": "function",
        "function": {
            "name": "get_current_weather",
            "description": "获取给定位置的当前天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {
                        "type": "string",
                        "description": "城市或区，例如北京、海淀",
                    },
                },
                "required": ["location"],
            },
        }
    }
]

def get_current_weather(location):
    with open('cityCode_use.json','r') as file:
        data = json.load(file)
    city_code = ""
    weather_info = {}
    for loc in data:
        if location == loc["市名"]:
            city_code = loc["编码"]
        if city_code:
            weather_url = "http://t.weather.itboy.net/api/weather/city/" + city_code
            response = requests.get(weather_url)
            result1 = eval(response.text)
            forecast = result1["data"]["forecast"][0]
            weather_info ={
                "location": location,
                "high_temperature": forecast["high"],
                "low_temperature": forecast["low"],
                "week": forecast["week"],
                "type": forecast["type"],
            }

        return json.dump(weather_info,ensure_ascii=False)

def parse_response(response):
    response_message = response.choices[0].message
    if response_message.tool_calls:
        available_functions = {
            "get_current_weather": get_current_weather,
        }
        function_name = response_message.tool_calls[0].function.name
        function_to_call = available_functions[function_name]
        function_args = json.load(response_message.tool_calls[0].function.arguments)
        function_response = function_to_call(
            location = function_args.get("location"),
        )
        return function_response
















