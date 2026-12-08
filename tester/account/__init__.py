import check50
import check50.py

# The class Account(owner) has the attributes owner and balance (starts at 0) and
# the methods deposit(amount) and withdraw(amount). Amounts that are not greater
# than 0, and withdrawals larger than the balance, raise ValueError.
# str(account) gives "<owner>: <balance> kr".


def new_account(owner="Ada"):
    return check50.py.import_("account.py").Account(owner)


@check50.check()
def exists():
    """account.py finns"""
    check50.exists("account.py")


@check50.check(exists)
def importable():
    """account.py går att importera och har klassen Account"""
    try:
        module = check50.py.import_("account.py")
    except Exception:
        raise check50.Failure(
            "programmet kör input() när filen importeras",
            help='Lägg koden som använder klassen under  if __name__ == "__main__":')
    if not hasattr(module, "Account"):
        raise check50.Failure("hittade ingen klass som heter Account")


@check50.check(importable)
def new():
    """ett nytt konto har owner och balance 0"""
    account = new_account("Ada")
    if account.owner != "Ada":
        raise check50.Mismatch("Ada", repr(account.owner))
    if account.balance != 0:
        raise check50.Mismatch("0", repr(account.balance))


@check50.check(new)
def deposit():
    """deposit(100) och deposit(50) ger balance 150"""
    account = new_account()
    account.deposit(100)
    account.deposit(50)
    if account.balance != 150:
        raise check50.Mismatch("150", repr(account.balance))


@check50.check(deposit)
def withdraw():
    """deposit(100) och withdraw(30) ger balance 70"""
    account = new_account()
    account.deposit(100)
    account.withdraw(30)
    if account.balance != 70:
        raise check50.Mismatch("70", repr(account.balance))


def must_raise_valueerror(description, action):
    account = new_account()
    account.deposit(100)
    try:
        action(account)
    except ValueError:
        if account.balance != 100:
            raise check50.Failure(f"balance ändrades till {account.balance} trots felet")
        return
    raise check50.Failure(f"{description} gav inget ValueError")


@check50.check(withdraw)
def overdraft():
    """withdraw(500) med balance 100 ger ValueError och balance är kvar"""
    must_raise_valueerror("withdraw(500)", lambda a: a.withdraw(500))


@check50.check(deposit)
def negative_deposit():
    """deposit(-10) ger ValueError"""
    must_raise_valueerror("deposit(-10)", lambda a: a.deposit(-10))


@check50.check(withdraw)
def zero_withdrawal():
    """withdraw(0) ger ValueError"""
    must_raise_valueerror("withdraw(0)", lambda a: a.withdraw(0))


@check50.check(deposit)
def text():
    """str(account) ger "Ada: 150 kr\""""
    account = new_account("Ada")
    account.deposit(150)
    if str(account) != "Ada: 150 kr":
        raise check50.Mismatch("Ada: 150 kr", str(account))
