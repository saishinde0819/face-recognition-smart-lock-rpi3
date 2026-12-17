def is_authorized_label(label, known_labels):
    return label is not None and label in set(known_labels)
