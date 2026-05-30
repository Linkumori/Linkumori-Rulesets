# Copyright 2026 Subham Mahesh
#
# This file, whether in full or in part, is licensed under the Apache
# License, Version 2.0 (the "License") and the License Addendum; you
# may not use this file except in compliance with the License and the
# License Addendum. You may obtain a copy of the Apache License,
# Version 2.0 at:
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
# implied. See the License for the specific language governing
# permissions and limitations under the License and the License
# Addendum.

import json

def format_rules(input_file, output_file):
    """
  for unified formatting of rules in JSON file
    """
    try:
        # Read input JSON file
        with open(input_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Format the rules
        formatted_rules = []
        for rule in data:
            formatted_rule = {
                "id": rule["id"],
                "priority": rule["priority"],
                "action": rule["action"],
                "condition": rule["condition"]
            }
            formatted_rules.append(formatted_rule)
        
        # Write formatted rules to output file
        with open(output_file, 'w', encoding='utf-8') as f:
            # Write opening bracket
            f.write('[\n')
            
            # Write rules
            for i, rule in enumerate(formatted_rules):
                # Convert rule to JSON string with proper indentation
                rule_str = json.dumps(rule, indent=4)
                
                # Write rule
                f.write(rule_str)
                
                # Add comma if not last rule
                if i < len(formatted_rules) - 1:
                    f.write(',')
                
                # Add newline
                f.write('\n')
            
            # Write closing bracket
            f.write(']\n')
            
        print(f"Successfully formatted {len(formatted_rules)} rules")
        
    except Exception as e:
        print(f"Error processing JSON: {str(e)}")

def main():
    input_file = "rules1.json"  # Input file path
    output_file = "formatted_rules4.json"  # Output file path
    
    format_rules(input_file, output_file)

if __name__ == "__main__":
    main()
