user = request.args.get('user')
if not user:
    return "User parameter is required ❌"