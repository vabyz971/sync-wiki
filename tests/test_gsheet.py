from unittest.mock import patch, MagicMock
from src.gsheet import get_gsheet_data

@patch('src.gsheet.build')
def test_get_gsheet_data(mock_build):
    # Setup mock response
    mock_sheet = MagicMock()
    mock_service = MagicMock()
    mock_service.spreadsheets.return_value = mock_sheet
    mock_build.return_value = mock_service
    mock_sheet.values().batchGet().execute.return_value = {
        'valueRanges': [
            {'range': 'Sheet1!A1:Z1000', 'values': [['A1', 'B1'], ['A2', 'B2']]},
            {'range': 'Sheet2!A1:Z1000', 'values': [['C1', 'D1'], ['C2', 'D2']]}
        ]
    }

    # Execute
    result = get_gsheet_data()

    # Assert
    assert len(result) == 2
    assert result[0]['values'] == [['A1', 'B1'], ['A2', 'B2']]
    assert result[1]['values'] == [['C1', 'D1'], ['C2', 'D2']]
