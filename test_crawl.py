import unittest
from crawl import (get_urls_from_html,
                   get_first_paragraph_from_html,
                   normalize_url,
                   get_images_from_html,
                   get_heading_from_html,
                   extract_page_data)

class TestCrawl(unittest.TestCase):
    def test_normalize_url(self):
        input_url = "https://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)
    def test_normalize_url2(self):
        input_url = "https://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url3(self):
        input_url = "http://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url4(self):
        input_url = "http://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_heading_from_html_h1_only(self):
        html = """<html>
          <body>
            <h1>Welcome to Boot.dev</h1>
            <main>
              <p>Learn to code by building real projects.</p>
              <p>This is the second paragraph.</p>
            </main>
          </body>
        </html>"""
        actual = get_heading_from_html(html)
        expected = "Welcome to Boot.dev"
        self.assertEqual(actual, expected)

    def test_heading_from_html_h2_only(self):
        html = """<html>
          <body>
            <h2>Welcome to Boot.dev</h2>
            <main>
              <p>Learn to code by building real projects.</p>
              <p>This is the second paragraph.</p>
            </main>
          </body>
        </html>"""
        actual = get_heading_from_html(html)
        expected = "Welcome to Boot.dev"
        self.assertEqual(actual, expected)

    def test_heading_from_html_h1_and_h2(self):
        html = """<html>
          <body>
            <h1>Welcome to Boot.dev</h1>
            <h2>Have Fun</h2>
            <main>
              <p>Learn to code by building real projects.</p>
              <p>This is the second paragraph.</p>
            </main>
          </body>
        </html>"""
        actual = get_heading_from_html(html)
        expected = "Welcome to Boot.dev"
        self.assertEqual(actual, expected)

    def test_heading_from_html_no_header(self):
        html = """<html>
          <body>
            <main>
              <p>Learn to code by building real projects.</p>
              <p>This is the second paragraph.</p>
            </main>
          </body>
        </html>"""
        actual = get_heading_from_html(html)
        expected = ""
        self.assertEqual(actual, expected)


    def test_heading_from_html_h3_only(self):
        html = """<html>
          <body>
            <h3>Welcome to Boot.dev</h3>
            <main>
              <p>Learn to code by building real projects.</p>
              <p>This is the second paragraph.</p>
            </main>
          </body>
        </html>"""
        actual = get_heading_from_html(html)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_main_priority(self):
        html = """<html><body>
            <p>Outside paragraph.</p>
            <main>
                <p>Main paragraph.</p>
            </main>
        </body></html>"""
        actual = get_first_paragraph_from_html(html)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_main_priority_multiple(self):
        html = """<html><body>
            <p>Outside paragraph.</p>
            <main>
                <p>Main paragraph.</p>
                <p>Second paragraph.</p>
            </main>
        </body></html>"""
        actual = get_first_paragraph_from_html(html)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_main_priority(self):
        html = """<html><body>
            <p>Outside paragraph.</p>
        </body></html>"""
        actual = get_first_paragraph_from_html(html)
        expected = "Outside paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_main_priority_multiple(self):
        html = """<html><body>
            <p>Outside paragraph.</p>
            <p>Main paragraph.</p>
        </body></html>"""
        actual = get_first_paragraph_from_html(html)
        expected = "Outside paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_no_p(self):
        html = """<html><body>
            <h1>Header</h1>
        </body></html>"""
        actual = get_first_paragraph_from_html(html)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute(self):
        base_url = "https://crawler-test.com"
        input_body = """<html>
        <body>
            <a href="https://crawler-test.com"><span>Boot.dev</span></a>
        </body>
        </html>"""
        actual = get_urls_from_html(input_body, base_url)
        expected = ["https://crawler-test.com"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_absolute_multiple(self):
        base_url = "https://crawler-test.com"
        input_body = """<html>
        <body>
            <a href="https://crawler-test.com"><span>Boot.dev</span></a>
            <a href="https://crawler-test2.com"><span>Boot.dev</span></a>
        </body>
        </html>"""
        actual = get_urls_from_html(input_body, base_url)
        expected = ["https://crawler-test.com", "https://crawler-test2.com"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_relative_multiple(self):
        base_url = "https://crawler-test.com"
        input_body = """<html>
        <body>
            <a href="/join"><span>Boot.dev</span></a>
            <a href="/logout"><span>Boot.dev</span></a>
        </body>
        </html>"""
        actual = get_urls_from_html(input_body, base_url)
        expected = ["https://crawler-test.com/join", "https://crawler-test.com/logout"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_both(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="/path/one"><span>Boot.dev</span></a><a href="https://other.com/path/one"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/path/one", "https://other.com/path/one"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_relative(self):
        input_url = "https://crawler-test.com"
        input_body = """<html>
        <body>
            <img src="/logo.png" alt="Logo">
            <img src="/github.png" alt="github">
        </body>
        </html>"""
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png", "https://crawler-test.com/github.png"]
        self.assertEqual(actual, expected)


    def test_get_images_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = """<html>
        <body>
            <img src="/logo.png" alt="Logo">
            <img src="https://www.github.com/github.png" alt="github">
        </body>
        </html>"""
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png", "https://www.github.com/github.png"]
        self.assertEqual(actual, expected)

    def test_extract_page_data_basic(self):
        input_url = "https://crawler-test.com"
        input_body = '''<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>'''
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://crawler-test.com/link1"],
            "image_urls": ["https://crawler-test.com/image1.jpg"]
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_main_section(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <nav><p>Navigation paragraph</p></nav>
            <main>
                <h1>Main Title</h1>
                <p>Main paragraph content.</p>
            </main>
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        self.assertEqual(actual["heading"], "Main Title")
        self.assertEqual(actual["first_paragraph"], "Main paragraph content.")

    def test_extract_page_data_missing_elements(self):
        input_url = "https://crawler-test.com"
        input_body = "<html><body><div>No h1, p, links, or images</div></body></html>"
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": "https://crawler-test.com",
            "heading": "",
            "first_paragraph": "",
            "outgoing_links": [],
            "image_urls": [],
        }
        self.assertEqual(actual, expected)


if __name__ == '__main__':
    unittest.main()
