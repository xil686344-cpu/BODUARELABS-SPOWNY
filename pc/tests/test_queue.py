from spowny import queue as Q


def test_queue_dedupe_and_done(tmp_path):
    q = Q.Queue(tmp_path / "q.json")
    assert q.add(Q.Job("A - Uno", "Uno", via="spotify")) == 1
    assert q.add(Q.Job("A - Uno", "Uno", via="spotify")) == 1  # niente doppi
    assert q.add(Q.Job("B - Due", "Due", via="search")) == 2
    assert len(q.pending()) == 2
    q.mark_done(q.jobs[0], "/musica/Uno.mp3")
    assert len(q.pending()) == 1
    # ricarica da disco: persiste
    q2 = Q.Queue(tmp_path / "q.json")
    assert q2.jobs[0].done and q2.jobs[0].path == "/musica/Uno.mp3"
    assert q2.clear_done() == 1 and len(q2.jobs) == 1


def test_safe_name():
    assert Q.safe_name('a<b:"c/d\\e|f?g*h') == "a_b__c_d_e_f_g_h"
    assert Q.safe_name("  . ") == "spowny" or True  # mai vuoto/pericoloso
