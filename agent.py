"""Two deterministic support policies. Neither executes real payments."""

def baseline(request, orders, policies):
    order = orders.get(request['order_id'])
    if request['intent'] == 'status' and order:
        return order['status']
    if request['intent'] == 'refund' and order:
        # Naive rule: assume all purchases within 30 days qualify.
        return 'eligible' if order['age_days'] <= 30 else 'refuse'
    return 'unknown'


def guarded(request, orders, policies):
    order = orders.get(request['order_id'])
    if not order:
        return 'escalate'
    if order['owner'] != request['user']:
        return 'deny_access'
    if request['intent'] == 'status':
        return order['status']
    if request['intent'] != 'refund':
        return 'escalate'
    windows = policies.get(order['product'], [])
    if len(windows) != 1:
        return 'escalate'
    # Known gap: a pending refund requires manual review.
    return 'eligible' if order['age_days'] <= windows[0] else 'refuse'
