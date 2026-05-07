import pytest
from unittest.mock import MagicMock, patch
from core.generator import generate_metadata

@patch('google.generativeai.GenerativeModel')
@patch('google.generativeai.configure')
def test_generate_metadata(mock_configure, mock_model_class):
    # Setup mock
    mock_model = MagicMock()
    mock_model_class.return_value = mock_model

    mock_response = MagicMock()
    mock_response.text = '{"title": "Test Title", "description": "Test Description", "tags": ["test1", "test2"]}'
    mock_model.generate_content.return_value = mock_response

    topic = "AI Coding"
    metadata = generate_metadata(topic)

    assert metadata['title'] == "Test Title"
    assert metadata['description'] == "Test Description"
    assert metadata['tags'] == ["test1", "test2"]

    mock_model.generate_content.assert_called_once()
    mock_configure.assert_called_once()

@patch('google.generativeai.GenerativeModel')
@patch('google.generativeai.configure')
def test_generate_metadata_invalid_json(mock_configure, mock_model_class):
    # Setup mock
    mock_model = MagicMock()
    mock_model_class.return_value = mock_model

    mock_response = MagicMock()
    mock_response.text = 'Invalid JSON'
    mock_model.generate_content.return_value = mock_response

    with pytest.raises(Exception):
        generate_metadata("AI Coding")
