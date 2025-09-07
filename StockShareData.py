import html
from bs4 import BeautifulSoup
import requests

html = """<!DOCTYPE html>
<html>
<head>
<title>Page Title</title>
</head>
<body>
<h3><b id='boldest'>Lebron James</b></h3>
<p> Salary: $ 92,000,000 </p>
<h3> Stephen Curry</h3>
<p> Salary: $85,000, 000 </p>
<h3> Kevin Durant </h3>
<p> Salary: $73,200, 000</p>
</body>
</html>"""

soup = BeautifulSoup(html, 'html.parser')

print(soup.prettify())

print(soup.find('b'))

#Using the object sibling_2 and the property next_sibling to find the salary of Stephen Curry:
sibling_2 = soup.find('h3', string= 'Stephen Curry')
next_sibling = sibling_2.next_sibling

print(sibling_2.next_sibling)

