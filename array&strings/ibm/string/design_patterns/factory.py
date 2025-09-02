#The Factory Design Pattern is a creational pattern that provides an interface or method to create objects without exposing the creation logic to the client. Instead of instantiating classes directly, the client asks the factory for an object, and the factory decides which concrete class to return.

# It’s useful when the object creation process is complex, when you need to decide the type at runtime, or when you want to avoid tight coupling between the client and specific classes.

# For example, in an e-commerce platform, a PaymentGatewayFactory could return a PayPal, Stripe, or Razorpay handler based on configuration, without the client knowing which implementation is being used.


class Shape:
    def draw(self):
        pass

class Square(Shape):
    def draw(self):
        print("Shape is Square")

class Circle(Shape):
    def draw(self):
        print("Shape is Circle")

class ShapeFactory:
    @staticmethod
    def get_shape(type):
        if type.lower() == 'circle':
            return Circle()
        elif type.lower() == 'square':
            return Square()
        else:
            raise ValueError("Unknown Shape type")

shape1 = ShapeFactory.get_shape('circle')
shape1.draw()
shape2 = ShapeFactory.get_shape('square')
shape2.draw()
            


