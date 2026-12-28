"""A lista de leads precisa entregar o endereco inteiro para a tela."""

from prospectai import api, db


def test_lista_de_leads_traz_endereco_completo(tmp_path, monkeypatch):
    monkeypatch.setattr(db, "CAMINHO_BANCO", tmp_path / "t.db")
    c = db.conectar()
    db.inicializar(c)
    camp = db.inserir(c, "campanha", {"nome": "T", "cidade": "Campos", "uf": "RJ",
                                      "ramos": ["oficina"]})
    local = {"endereco": "Rua X, 10", "bairro": "Centro", "cidade": "Campos", "uf": "RJ",
             "cep": "28000-000", "lat": -21.7, "lng": -41.3}
    emp = db.inserir(c, "empresa", {"campanha_id": camp, "nome": "Oficina X",
                                    "nome_norm": "oficina x", "fonte": "osm",
                                    "fonte_id": "1", **local})
    db.inserir(c, "campanha_empresa", {"campanha_id": camp, "empresa_id": emp})
    aud = db.inserir(c, "auditoria", {"empresa_id": emp})
    db.inserir(c, "score", {"empresa_id": emp, "auditoria_id": aud, "dor": 1, "dinheiro": 1,
                            "timing": 1, "total": 50, "faixa": "B", "versao_modelo": "t"})
    c.commit()
    c.close()

    lead = api.leads(camp)[0]

    assert {k: lead[k] for k in local} == local
