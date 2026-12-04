"""ツールのテスト（LLMもAPIキーも使わない）。"""

import json

from app import tools


def test_glossary_ids_are_unique_and_related_links_exist():
    terms = tools.load_glossary()
    ids = [t["id"] for t in terms]
    assert len(ids) == len(set(ids))
    for t in terms:
        for r in t["related"]:
            assert r in ids, f"{t['id']} の related に存在しない id: {r}"


def test_search_finds_term_by_name_and_alias():
    for query in ["LoRA", "lora", "Low-Rank Adaptation"]:
        hits = json.loads(tools.search_glossary(query))
        assert hits[0]["term"] == "LoRA", query


def test_search_finds_course_specific_term():
    hits = json.loads(tools.search_glossary("lecNN-start"))
    assert hits[0]["term"] == "lecNN-start タグ"


def test_search_limits_number_of_results():
    hits = json.loads(tools.search_glossary("エージェント"))
    assert 1 <= len(hits) <= tools.MAX_RESULTS


def test_search_reports_not_found():
    assert "見つかりませんでした" in tools.search_glossary("存在しない用語xyz")


def test_lecture_summary():
    assert "エージェント" in tools.get_lecture_summary(3)
    assert "まだありません" in tools.get_lecture_summary(99)


def test_make_quiz_returns_term_question_and_answer(monkeypatch):
    monkeypatch.setattr(tools.random, "choice", lambda terms: terms[0])

    quiz = json.loads(tools.make_quiz(2))
    expected_term = next(term for term in tools.load_glossary() if term["lecture"] == 2)

    assert quiz["question"] == f"「{expected_term['term']}」の意味は？"
    assert quiz["answer"]


def test_make_quiz_reports_lecture_outside_range():
    assert "講義番号 0 は範囲外です" in tools.make_quiz(0)
    assert "1〜6" in tools.make_quiz(7)
    assert "第5回の用語は見つかりませんでした" in tools.make_quiz(5)


def test_save_learning_log_writes_json(monkeypatch, tmp_path):
    monkeypatch.setattr(tools, "LEARNING_LOG_DIR", tmp_path)

    message = tools.save_learning_log({"question": "LoRAとは？", "progress": "理解した"})

    files = list(tmp_path.glob("*.json"))
    assert len(files) == 1
    assert json.loads(files[0].read_text(encoding="utf-8")) == {
        "question": "LoRAとは？",
        "progress": "理解した",
    }
    assert str(files[0]) in message


def test_save_answer_with_approval_requires_confirmation(monkeypatch, tmp_path):
    monkeypatch.setattr(tools, "LEARNING_LOG_DIR", tmp_path)

    message = tools.save_answer_with_approval(
        "LoRAとは？",
        "低ランク適応です。",
        lambda _: "n",
    )

    assert message == "学習ログは保存しませんでした。"
    assert list(tmp_path.glob("*.json")) == []


def test_save_answer_with_approval_writes_question_and_answer(monkeypatch, tmp_path):
    monkeypatch.setattr(tools, "LEARNING_LOG_DIR", tmp_path)

    message = tools.save_answer_with_approval(
        "LoRAとは？",
        "低ランク適応です。",
        lambda _: "はい",
    )

    files = list(tmp_path.glob("*.json"))
    assert len(files) == 1
    assert json.loads(files[0].read_text(encoding="utf-8")) == {
        "question": "LoRAとは？",
        "answer": "低ランク適応です。",
    }
    assert str(files[0]) in message


def test_default_question_of_lecture1_is_answerable_from_glossary():
    """第1回の既定の質問（app.ask）は、第3回のエージェントが用語集で正しく答えられること。"""
    from app.ask import DEFAULT_QUESTION

    assert "3レベル" in DEFAULT_QUESTION
    hits = json.loads(tools.search_glossary("3レベル"))
    assert hits[0]["term"] == "宿題の3レベル"
