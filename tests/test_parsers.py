from web_scraper.parsers import parse_quotes

def test_parse_quotes_basic():
    html = '''
    <div class="quote">
      <span class="text">“Hello”</span>
      <small class="author">Me</small>
      <div class="tags"><a class="tag">tag1</a></div>
    </div>
    '''
    rows = parse_quotes(html)
    assert len(rows) == 1
    assert rows[0]["author"] == "Me"
    assert rows[0]["tags"] == ["tag1"]
