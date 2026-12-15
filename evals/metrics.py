

def f1_for_class(gold: list[str], pred: list[str], cls: str) -> float:
    tp = fp = fn = 0
    for g, p in zip(gold, pred):    
        if g == cls and p == cls:   
            tp += 1
        if g!= cls and p == cls:
            fp += 1
        if g == cls and p != cls:
            fn += 1
    if tp == 0:
        return 0.0       
    precision = tp / (tp + fp)    
    recall = tp / (tp + fn)   
    f1 = 2 * precision * recall / (precision + recall)         
    return f1


def macro_f1(gold: list[str], pred: list[str], classes: list[str]) -> float:
    total = 0
    for cls in classes:
        total += f1_for_class(gold, pred, cls)
    return total / len(classes)
