# Atividades Práticas com Roboflow — Inteligência Artificial Aplicada

Repositório com a documentação, respostas e exemplos visuais das atividades práticas de Visão Computacional (Detecção de Objetos e Segmentação de Instâncias).

---

## Atividade 1 | Detecção de lixo no pátio

- **Tipo de projeto no Roboflow:** `Object Detection`
- **Classes:** `garrafa`, `lata`
- **Exemplos gerados:** `entregas/atividade1_anotada_1.jpg` e `entregas/atividade1_anotada_2.jpg`

### Conclusão
Sim, o modelo ajudaria a equipe de limpeza a identificar rapidamente em quais pontos do pátio há garrafas e latas descartadas, otimizando a rota de recolhimento após o intervalo.

**O que ainda precisaria melhorar:**
- Aumentar a quantidade e variedade de fotos (diferentes horários, sombras, ângulos e objetos parcialmente amassados ou escondidos).
- Incluir mais exemplos negativos (imagens sem lixo, folhas secas, copos ou pedras) para reduzir falsos positivos.

---

## Atividade 2 | Segmentação de folhas danificadas

- **Tipo de projeto no Roboflow:** `Instance Segmentation`
- **Classe:** `area_danificada`
- **Exemplos gerados:** `entregas/atividade2_segmentada_1.jpg` e `entregas/atividade2_segmentada_2.jpg`

### Conclusão
Sim, o modelo ajudaria a acompanhar visualmente a evolução das áreas amareladas ou danificadas nas folhas da horta ao longo do tempo, permitindo estimar a proporção afetada de cada folha.

**Quais erros poderiam prejudicar essa análise:**
- **Falsos positivos:** confundir reflexos de luz, gotas de água ou sombras com áreas danificadas.
- **Falsos negativos:** deixar de marcar áreas levemente amareladas por falta de contraste ou iluminação inadequada.
- **Polígonos imprecisos:** incluir partes saudáveis dentro da marcação, distorcendo o cálculo da área afetada.

---

## Para comparar

**Por que, no primeiro problema, uma caixa ao redor do objeto pode ser suficiente, enquanto, no segundo, é útil marcar o contorno da área danificada?**

No primeiro problema (lixo no pátio), o objetivo é apenas **localizar e contar** onde estão as garrafas e latas; uma caixa delimitadora (*bounding box*) já informa a posição e a classe do objeto de forma rápida e suficiente. Já no segundo problema (folhas danificadas), a equipe precisa **acompanhar quanto de cada folha está afetado** — como as manchas têm formatos irregulares, uma caixa retangular incluiria muita área saudável ao redor, enquanto o polígono de segmentação acompanha o contorno exato da lesão e permite medir a área afetada com precisão.

