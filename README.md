# SpoofWave email API client

A minimal Python client for one authorized email test. This replaces the mistakenly copied call-account script. The legacy filename `spoofcall.py` is retained.

## Setup and usage

Requires Python 3 and `requests` (`python -m pip install requests`). Set `SPOOFWAVE_LICENSE_KEY` in your environment; never put your license in source control.

```sh
python spoofcall.py --sender-name "Authorized test" --sender-email sender@example.com --recipient-email recipient@example.com --subject "Test" --message "Authorized test message" --server 1
```

Replace example addresses with addresses you have permission to test. The script asks you to type `SEND` before making a real request. It uses the documented form-encoded email endpoint, not the call endpoint. Server must be 1 or 2.

Requests have a timeout and are not automatically retried. A success response indicates API acceptance, not delivery. If a timeout occurs, verify the outcome before sending again.

[Current API documentation](https://docs.spoofwave.com/api-reference/spoof/email-spoof) · [Website](https://spoofwave.com) · [Support](mailto:x@spoofwave.com)
