
def explain_python(topic, language):

    lessons = {
        "Variable": {
            "English": "A variable is a name used to store data.\nExample: age = 20",
            "Hindi": "Variable ek naam hota hai jisme hum data store karte hain.\nExample: age = 20"
        },

        "Loop": {
            "English": "A loop repeats a block of code multiple times.\nExample: for i in range(5): print(i)",
            "Hindi": "Loop ka use kisi code ko baar-baar execute karne ke liye hota hai.\nExample: for i in range(5): print(i)"
        },

        "Function": {
            "English": "A function is a reusable block of code.\nExample: def greet(): print('Hello')",
            "Hindi": "Function reusable code ka block hota hai.\nExample: def greet(): print('Hello')"
        },

        "List": {
            "English": "A list stores multiple items in one variable.\nExample: fruits = ['Apple', 'Mango']",
            "Hindi": "List ek variable mein multiple items store karti hai.\nExample: fruits = ['Apple', 'Mango']"
        }
    }

    if topic in lessons:
        return lessons[topic][language]

    return "This topic will be added soon."
