import json

def lambda_handler(event, context):
    # Check test flag from console test event or API query string
    params = (event.get('queryStringParameters') or {})
    # For direct Lambda console testing, accept {"fail": true}
    body_fail = (event.get('fail') or False)

    should_fail = False
    if isinstance(body_fail, bool) and body_fail:
        should_fail = True
    if isinstance(body_fail, str) and body_fail.lower() in ("1","true","yes"):
        should_fail = True
    if (params.get('fail') or "").lower() in ("1","true","yes"):
        should_fail = True

    if should_fail:
        raise Exception("Intentional test failure to trigger CloudWatch alarm")

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"ok": True, "note": "Include ?fail=true or {\"fail\": true} to simulate an error."})
    }
