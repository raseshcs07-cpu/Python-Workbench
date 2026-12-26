from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print("Encountered a start tag:", tag)
        
    def handle_endtag(self, tag):
        print("Encountered an end tag :", tag)
        
    def handle_data(self, data):
        print("Encountered some data  :", data)

parser = MyHTMLParser()
parser.feed('<html><head><title>Test</title></head>'
            '<body><h1>Parse me!</h1></body></html>')



# HTML
# Hypertext Markup Language is a standard markup language used for creating World Wide Web pages.

# Parsing
# Parsing is the process of syntactic analysis of a string of symbols. It involves resolving a string into its component parts and describing their syntactic roles.

# HTMLParser
# An HTMLParser instance is fed HTML data and calls handler methods when start tags, end tags, text, comments, and other markup elements are encountered.

# .handle_starttag(tag, attrs)
# This method is called to handle the start tag of an element. (For example: <div class='marks'>)
# The tag argument is the name of the tag converted to lowercase.
# The attrs argument is a list of (name, value) pairs containing the attributes found inside the tag’s <> brackets.

# .handle_endtag(tag)

# This method is called to handle the end tag of an element. (For example: </div>)
# The tag argument is the name of the tag converted to lowercase.


# .handle_startendtag(tag,attrs)

# This method is called to handle the empty tag of an element. (For example: <br />)
# The tag argument is the name of the tag converted to lowercase.
# The attrs argument is a list of (name, value) pairs containing the attributes found inside the tag’s <> brackets.



# \\\
# Encountered a start tag: html
# Encountered a start tag: head
# Encountered a start tag: title
# Encountered some data  : Test
# Encountered an end tag : title
# Encountered an end tag : head
# Encountered a start tag: body
# Encountered a start tag: h1
# Encountered some data  : Parse me!
# Encountered an end tag : h1
# Encountered an end tag : body
# Encountered an end tag : html  



import sys
from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):

    def handle_starttag(self, tag, attrs):
        print("Start :", tag)

        for attr, value in attrs:
            print("->", attr, ">", value)

    def handle_endtag(self, tag):
        print("End   :", tag)

    def handle_startendtag(self, tag, attrs):
        print("Empty :", tag)

        for attr, value in attrs:
            print("->", attr, ">", value)


n = int(sys.stdin.readline())

parser = MyHTMLParser()

for _ in range(n):
    parser.feed(sys.stdin.readline())

parser.close()



# .handle_comment(data)
# This method is called when a comment is encountered (e.g. <!--comment-->).
# The data argument is the content inside the comment tag:
from html.parser import HTMLParserr

class MyHTMLParser(HTMLParser):
    def handle_comment(self, data):
          print("Comment  :", data)
          
# .handle_data(data)
# This method is called to process arbitrary data (e.g. text nodes and the content of <script>...</script> and <style>...</style>).
# The data argument is the text content of HTML.

from html.parser import HTMLParserr

class MyHTMLParser(HTMLParser):
    def handle_data(self, data):
        print("Data     :", data)



from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):

    def handle_comment(self, data):
        if '\n' in data:
            print(">>> Multi-line Comment")
            print(data)
        else:
            print(">>> Single-line Comment")
            print(data)

    def handle_data(self, data):
        if data != '\n':
            print(">>> Data")
            print(data)

n = int(input())

html = ""
for i in range(n):
    html += input() + '\n'

parser = MyHTMLParser()
parser.feed(html)




from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):

      def handle_starttag(self, tag, attrs):
        print(tag)

        for attr, value in attrs:
            print("->", attr, ">", value)
            
      def handle_endtag(self, tag):
        pass

      def handle_startendtag(self, tag, attrs):
         print(tag)
 
         for attr, value in attrs:
            print("->", attr, ">", value)
      
n = int(input())

html = ""
for i in range(n):
    html += input() + '\n'

parser = MyHTMLParser()
parser.feed(html)





# HTML LIBRARY




from html.parser import HTMLParser

class MyParser(HTMLParser):

    def handle_starttag(self, tag, attrs):
        print("Start tag:", tag)

    def handle_endtag(self, tag):
        print("End tag:", tag)

html = "<html><body><h1>Hello</h1></body></html>"

parser = MyParser()
parser.feed(html)





import re

text = "<h1>Hello</h1>"

start = re.findall(r"<(\w+)>", text)
end = re.findall(r"</(\w+)>", text)

print("Start Tags:", start)
print("End Tags:", end)


from html.parser import HTMLParser

class MyHTMLParser(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print("Encountered a start tag:", tag)
        
    def handle_endtag(self, tag):
        print("Encountered an end tag :", tag)
        
    def handle_data(self, data):
        print("Encountered some data  :", data)

parser = MyHTMLParser()
parser.feed('<html><head><title>Test</title></head>'
            '<body><h1>Parse me!</h1></body></html>')



