-- =============================================================================
-- SQL Expert (v0.0.1-beta.1) — Modelos Portáveis e Seguros (ANSI SQL)
-- Autor: Charles Corrêa
-- =============================================================================

-- 1. CTE + Window Function para Ranking sem Subquery Acoplada
WITH pedidos_ranqueados AS (
    SELECT
        p.cliente_id,
        p.id AS pedido_id,
        p.criado_em,
        p.valor_total,
        ROW_NUMBER() OVER (
            PARTITION BY p.cliente_id
            ORDER BY p.criado_em DESC, p.id DESC
        ) AS rn
    FROM pedidos p
    WHERE p.status = 'PAGO'
)
SELECT cliente_id, pedido_id, criado_em, valor_total
FROM pedidos_ranqueados
WHERE rn = 1;

-- 2. Paginação Keyset (Cursor) — O(log N) em vez de OFFSET alto
-- Parâmetros bind: :ultimo_criado_em, :ultimo_id, :limite
SELECT id, cliente_id, criado_em, valor_total
FROM pedidos
WHERE (criado_em < :ultimo_criado_em)
   OR (criado_em = :ultimo_criado_em AND id < :ultimo_id)
ORDER BY criado_em DESC, id DESC
FETCH FIRST :limite ROWS ONLY;

-- 3. Upsert Portável ANSI SQL:2003+ (MERGE)
MERGE INTO estoque_saldo AS dst
USING (
    SELECT :produto_id AS produto_id, :delta AS delta
) AS src
ON (dst.produto_id = src.produto_id)
WHEN MATCHED THEN
    UPDATE SET dst.quantidade = dst.quantidade + src.delta
WHEN NOT MATCHED THEN
    INSERT (produto_id, quantidade)
    VALUES (src.produto_id, src.delta);
