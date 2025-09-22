from validate_email import validate_email

is_valid = validate_email('samuelicaroferreiradesign@gmail.com', verify=True)

if is_valid:
    print("é valido")
else:
    print("nao é valido")