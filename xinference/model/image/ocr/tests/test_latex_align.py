# CI: linux
# Copyright 2022-2026 Xinference Holdings Pte. Ltd
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import pytest

from ..latex import process_ocr_result_with_latex

ROWS = r"a &= b + c \\" + "\n" + r"d &= e"


@pytest.mark.parametrize("environment", ["align", "align*"])
def test_align_rows_stay_in_an_alignment_environment(environment):
    text = f"Then\n\\begin{{{environment}}}\n{ROWS}\n\\end{{{environment}}}\nholds."

    assert process_ocr_result_with_latex(text) == (
        "Then\n\n$$\n\\begin{aligned}\n" + ROWS + "\n\\end{aligned}\n$$\n\nholds."
    )


def test_environments_without_alignment_marks_are_unwrapped():
    text = "\\begin{equation}\nE = mc^2\n\\end{equation}"

    assert process_ocr_result_with_latex(text) == "\n$$\nE = mc^2\n$$\n"
