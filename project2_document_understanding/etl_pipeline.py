import pandas as pd

def extract_from_acm():
    # Placeholder: Connect to ACM system and extract data
    data = pd.DataFrame({'field1': [1,2], 'field2': ['a','b']})
    return data

def transform_data(data):
    # Clean and transform
    data['field1'] = data['field1'] * 2
    return data

def load_to_warehouse(data):
    # Load to data warehouse
    data.to_csv('warehouse.csv', index=False)

if __name__ == "__main__":
    data = extract_from_acm()
    transformed = transform_data(data)
    load_to_warehouse(transformed)