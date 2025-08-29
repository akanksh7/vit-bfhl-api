from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

def process_data(data_array):
    """
    Process the input data array and categorize elements
    """
    odd_numbers = []
    even_numbers = []
    alphabets = []
    special_characters = []
    numbers_sum = 0
    all_alphabets = ""
    
    for item in data_array:
        item_str = str(item)
        
        # Check if the item is a number
        if item_str.isdigit():
            num = int(item_str)
            numbers_sum += num
            
            if num % 2 == 0:
                even_numbers.append(item_str)
            else:
                odd_numbers.append(item_str)
        
        # Check if the item is purely alphabetic
        elif item_str.isalpha():
            alphabets.append(item_str.upper())
            all_alphabets += item_str
        
        # Handle mixed or special character strings
        else:
            # Process each character in the string
            for char in item_str:
                if char.isalpha():
                    alphabets.append(char.upper())
                    all_alphabets += char
                elif not char.isdigit():
                    special_characters.append(char)
    
    # Create the concatenated string with alternating caps
    concat_string = create_alternating_caps(all_alphabets[::-1])
    
    return {
        "odd_numbers": odd_numbers,
        "even_numbers": even_numbers,
        "alphabets": alphabets,
        "special_characters": special_characters,
        "sum": str(numbers_sum),
        "concat_string": concat_string
    }

def create_alternating_caps(text):
    """
    Create alternating caps for alphabetic characters
    """
    result = ""
    should_be_upper = True
    
    for char in text:
        if char.isalpha():
            if should_be_upper:
                result += char.upper()
            else:
                result += char.lower()
            should_be_upper = not should_be_upper
        else:
            result += char
    
    return result

@app.route('/bfhl', methods=['POST'])
def handle_post():
    """
    Main POST endpoint for processing data
    """
    try:
        # Get JSON data from request
        request_data = request.get_json()
        
        # Validate input
        if not request_data or 'data' not in request_data:
            return jsonify({
                "is_success": False,
                "error": "Invalid input. 'data' field is required."
            }), 400
        
        data = request_data['data']
        
        if not isinstance(data, list):
            return jsonify({
                "is_success": False,
                "error": "Invalid input. 'data' must be an array."
            }), 400
        
        processed = process_data(data)
        user_id = "akanksh_gprabhu_29072004" 
        email = "akanksh.gprabhu2022@vitstudent.ac.in" 
        roll_number = "22BCE0122"  
        
        response = {
            "is_success": True,
            "user_id": user_id,
            "email": email,
            "roll_number": roll_number,
            "odd_numbers": processed["odd_numbers"],
            "even_numbers": processed["even_numbers"],
            "alphabets": processed["alphabets"],
            "special_characters": processed["special_characters"],
            "sum": processed["sum"],
            "concat_string": processed["concat_string"]
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({
            "is_success": False,
            "error": str(e)
        }), 500

@app.route('/bfhl', methods=['GET'])
def handle_get():
    """
    GET endpoint for testing
    """
    return jsonify({"operation_code": 1}), 200

@app.route('/')
def home():
    """
    Root endpoint
    """
    return jsonify({
        "message": "BFHL API is running. Use POST /bfhl to process data."
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)