import cgi

print("Content-type:text/html\n")

form = cgi.FieldStorage()
temp = int(form.getvalue("temp"))

print("<html><body>")

if temp >= 25:
    print("<h3>You can wear light and soft clothes.</h3>")
else:
    print("<h3>It is cold. Wear a jacket or pullover.</h3>")

print("</body></html>")