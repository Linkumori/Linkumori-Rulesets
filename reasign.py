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

def reassign_ids_and_minify_json(input_file, output_file):
    # Read the input JSON file
    with open(input_file, 'r') as f:
        data = json.load(f)

    # Reassign rule IDs
    for index, rule in enumerate(data, start=1):
        rule['id'] = index

    # Open the output file
    with open(output_file, 'w') as f:
        # Write the opening bracket
        f.write('[\n')

        # Iterate through each rule
        for i, rule in enumerate(data):
            # Minify the individual rule
            minified_rule = json.dumps(rule, separators=(',', ':'))
            
            # Write the minified rule
            f.write(minified_rule)
            
            # Add a comma if it's not the last rule
            if i < len(data) - 1:
                f.write(',\n')
            else:
                f.write('\n')

        # Write the closing bracket
        f.write(']\n')

# Process files from rules1.json to rules7.json
for i in range(1, 10):
    input_file = f'rules{i}.json'
    output_file = f'rules{i}.json'
    reassign_ids_and_minify_json(input_file, output_file)
    print(f"Processed {input_file}: Rules have been reassigned IDs and minified. The output has been saved to {output_file}")

print("All files have been processed successfully.")
