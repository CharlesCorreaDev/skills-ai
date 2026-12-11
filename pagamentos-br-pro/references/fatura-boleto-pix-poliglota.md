# Fatura Híbrida: Boleto (ITF-25) + QR Code Pix (Bolepix) no Mesmo Documento

Este guia mostra como gerar uma **fatura / boleto híbrido (Bolepix)** contendo **Linha Digitável (47 dígitos) + Código de Barras ITF-25 (44 posições) + QR Code Pix (`BR Code` / `pixCopiaECola`)** no mesmo documento (PDF ou HTML imprimível) em **9 linguagens**: PHP, Python, Node.js, JavaScript, Go, Rust, C#, VB.NET e Delphi.

---

## 1. Anatomia Obrigatória do Documento Híbrido

1. **Liquidação Única (CIP/NPC):** o banco/PSP registra o boleto híbrido e retorna a `linhaDigitavel`, o `codigoBarras` (44 dígitos) e o `pixCopiaECola` (EMV). Se o cliente pagar pelo QR Code Pix, o boleto é baixado automaticamente (e vice-versa).
2. **Dados Visíveis:**
   - Beneficiário (Razão Social + CNPJ Alfanumérico), Pagador (Nome + CPF/CNPJ), Nosso Número, Vencimento, Valor (R$).
   - **Bloco Pix:** imagem do QR Code + texto `Copia e Cola` para pagamento instantâneo.
   - **Bloco Boleto:** Linha Digitável formatada + Código de Barras **Intercalado 2 de 5 (ITF-25)**.

---

## 2. Template HTML/CSS Base (Compartilhado para PDF / Print)

Ideal para motores HTML-to-PDF (`Dompdf`, `WeasyPrint`, `Puppeteer`, `wkhtmltopdf`) ou impressão direta no navegador:

```html
<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<style>
  body { font-family: Arial, sans-serif; font-size: 12px; color: #111; margin: 24px; }
  .box { border: 1px solid #333; padding: 12px; margin-bottom: 12px; }
  .grid { display: flex; justify-content: space-between; align-items: center; gap: 16px; }
  .linha-digitavel { font-size: 15px; font-weight: bold; letter-spacing: 1px; }
  .pix-box { text-align: center; border-left: 1px dashed #666; padding-left: 16px; }
  @media print { body { margin: 8mm; } }
</style>
</head>
<body>
  <div class="box grid">
    <div>
      <strong>Fatura / Boleto Híbrido</strong><br>
      Beneficiário: Empresa Exemplo LTDA · CNPJ: 12.345.678/0001-99<br>
      Pagador: Cliente Teste · Vencimento: 20/12/2026 · <strong>Valor: R$ 150,00</strong>
    </div>
    <div class="pix-box">
      <strong>Pague com Pix</strong><br>
      <img src="{{QR_PIX_DATA_URI}}" width="120" height="120" alt="QR Code Pix"><br>
      <small>Escaneie ou use Pix Copia e Cola</small>
    </div>
  </div>
  <div class="box">
    <div class="linha-digitavel">{{LINHA_DIGITAVEL}}</div><br>
    <img src="{{BARCODE_ITF25_DATA_URI}}" height="55" alt="Código de Barras ITF-25">
  </div>
</body>
</html>
```

---

## 3. Implementações por Linguagem

### 3.1. PHP (`picqer/php-barcode-generator` + `endroid/qr-code` + `dompdf/dompdf`)
```php
<?php
use Picqer\Barcode\BarcodeGeneratorPNG;
use Endroid\QrCode\Builder\Builder;
use Dompdf\Dompdf;

$barcodeGen = new BarcodeGeneratorPNG();
$barcodeB64 = base64_encode($barcodeGen->getBarcode($codigoBarras44, $barcodeGen::TYPE_INTERLEAVED_2_5, 2, 55));

$qrResult = Builder::create()->data($pixCopiaECola)->size(180)->margin(4)->build();
$qrB64 = base64_encode($qrResult->getString());

$html = str_replace(
    ['{{LINHA_DIGITAVEL}}', '{{BARCODE_ITF25_DATA_URI}}', '{{QR_PIX_DATA_URI}}'],
    [$linhaDigitavel, "data:image/png;base64,$barcodeB64", "data:image/png;base64,$qrB64"],
    $templateHtml
);

$dompdf = new Dompdf();
$dompdf->loadHtml($html);
$dompdf->setPaper('A4', 'portrait');
$dompdf->render();
file_put_contents('fatura-hibrida.pdf', $dompdf->output());
```

### 3.2. Python (`python-barcode` + `qrcode` + `weasyprint`)
```python
import base64, io
import barcode
from barcode.writer import ImageWriter
import qrcode
from weasyprint import HTML

def to_data_uri(img_bytes: bytes) -> str:
    return "data:image/png;base64," + base64.b64encode(img_bytes).decode()

buf_bar = io.BytesIO()
barcode.get("itf", codigo_barras_44, writer=ImageWriter()).write(buf_bar, {"write_text": False})

buf_qr = io.BytesIO()
qrcode.make(pix_copia_e_cola).save(buf_qr, format="PNG")

html = (template_html
    .replace("{{LINHA_DIGITAVEL}}", linha_digitavel)
    .replace("{{BARCODE_ITF25_DATA_URI}}", to_data_uri(buf_bar.getvalue()))
    .replace("{{QR_PIX_DATA_URI}}", to_data_uri(buf_qr.getvalue())))

HTML(string=html).write_pdf("fatura-hibrida.pdf")
```

### 3.3. Node.js (`bwip-js` + `qrcode` + `puppeteer`)
```javascript
import bwipjs from 'bwip-js';
import QRCode from 'qrcode';
import puppeteer from 'puppeteer';

const barPng = await bwipjs.toBuffer({ bcid: 'interleaved2of5', text: codigoBarras44, height: 14, includetext: false });
const qrDataUri = await QRCode.toDataURL(pixCopiaECola, { width: 180, margin: 1 });

const html = templateHtml
  .replace('{{LINHA_DIGITAVEL}}', linhaDigitavel)
  .replace('{{BARCODE_ITF25_DATA_URI}}', `data:image/png;base64,${barPng.toString('base64')}`)
  .replace('{{QR_PIX_DATA_URI}}', qrDataUri);

const browser = await puppeteer.launch({ headless: 'new' });
const page = await browser.newPage();
await page.setContent(html, { waitUntil: 'networkidle0' });
await page.pdf({ path: 'fatura-hibrida.pdf', format: 'A4', printBackground: true });
await browser.close();
```

### 3.4. JavaScript (Browser — `JsBarcode` + `qrcode` + `window.print()`)
```html
<canvas id="barcode-itf"></canvas>
<canvas id="qr-pix"></canvas>
<script src="https://cdn.jsdelivr.net/npm/jsbarcode@3.11.6/dist/JsBarcode.all.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/qrcode@1.5.3/build/qrcode.min.js"></script>
<script>
  JsBarcode("#barcode-itf", codigoBarras44, { format: "ITF", displayValue: false, height: 55, width: 2 });
  QRCode.toCanvas(document.getElementById("qr-pix"), pixCopiaECola, { width: 140 });
  // window.print() gera o PDF nativo via navegador
</script>
```

### 3.5. Go (`boombuler/barcode/twooffive` + `skip2/go-qrcode` + `go-pdf/fpdf`)
```go
package main

import (
	"bytes"
	"image/png"
	"github.com/boombuler/barcode"
	"github.com/boombuler/barcode/twooffive"
	"github.com/go-pdf/fpdf"
	"github.com/skip2/go-qrcode"
)

func gerarFaturaPDF(linhaDig, codBarras44, pixPayload string) error {
	bar, _ := twooffive.Encode(codBarras44, true)
	barScaled, _ := barcode.Scale(bar, 400, 60)
	var barBuf bytes.Buffer
	_ = png.Encode(&barBuf, barScaled)

	qrPng, _ := qrcode.Encode(pixPayload, qrcode.Medium, 180)

	pdf := fpdf.New("P", "mm", "A4", "")
	pdf.AddPage()
	pdf.SetFont("Arial", "B", 12)
	pdf.Cell(0, 10, "Fatura Hibrida (Boleto + Pix)")
	pdf.Ln(10)
	pdf.RegisterImageOptionsReader("qr", fpdf.ImageOptions{ImageType: "PNG"}, bytes.NewReader(qrPng))
	pdf.ImageOptions("qr", 150, 20, 40, 40, false, fpdf.ImageOptions{}, 0, "")
	pdf.SetFont("Arial", "", 10)
	pdf.Cell(0, 10, linhaDig)
	pdf.RegisterImageOptionsReader("bar", fpdf.ImageOptions{ImageType: "PNG"}, &barBuf)
	pdf.ImageOptions("bar", 10, 70, 110, 18, false, fpdf.ImageOptions{}, 0, "")
	return pdf.OutputFileAndClose("fatura-hibrida.pdf")
}
```

### 3.6. Rust (`barcoders` + `qrcode` + `printpdf`)
```rust
use barcoders::sym::tf::TF;
use qrcode::QrCode;
use image::Luma;

pub fn gerar_ativos_fatura(cod_barras_44: &str, pix_payload: &str) {
    // 1. Código de barras ITF-25 (Interleaved 2 of 5)
    let itf = TF::interleaved(cod_barras_44).expect("ITF inválido");
    let encoded: Vec<u8> = itf.encode(); // bits 0/1 para desenhar retângulos no PDF (printpdf)

    // 2. QR Code Pix
    let code = QrCode::new(pix_payload.as_bytes()).expect("QR inválido");
    let qr_img = code.render::<Luma<u8>>().min_dimensions(180, 180).build();
    qr_img.save("qr_pix.png").unwrap();
    // Incorpore `encoded` (retângulos vetoriais) e `qr_pix.png` no `printpdf::PdfDocument`.
}
```

### 3.7. C# (.NET — `QRCoder` + `ZXing.Net` + `QuestPDF`)
```csharp
using QRCoder;
using ZXing;
using ZXing.Common;
using QuestPDF.Fluent;
using QuestPDF.Helpers;

byte[] qrBytes = PngByteQRCodeHelper.GetQRCode(pixCopiaECola, QRCodeGenerator.ECCLevel.M, 5);
var writer = new BarcodeWriterPixelData {
    Format = BarcodeFormat.ITF,
    Options = new EncodingOptions { Height = 60, Width = 420, Margin = 2, PureBarcode = true }
};
var pixelData = writer.Write(codigoBarras44); // converta para PNG/Bitmap e passe ao QuestPDF

Document.Create(c => c.Page(p => {
    p.Size(PageSizes.A4);
    p.Margin(20);
    p.Content().Column(col => {
        col.Item().Text($"Linha Digitável: {linhaDigitavel}").Bold();
        col.Item().Image(qrBytes);
        // col.Item().Image(barcodePngBytes);
    });
})).GeneratePdf("fatura-hibrida.pdf");
```

### 3.8. VB.NET (.NET — `QRCoder` + `ZXing.Net` + `QuestPDF`)
```vb
Imports QRCoder
Imports ZXing
Imports ZXing.Common
Imports QuestPDF.Fluent
Imports QuestPDF.Helpers

Dim qrBytes As Byte() = PngByteQRCodeHelper.GetQRCode(pixCopiaECola, QRCodeGenerator.ECCLevel.M, 5)
Dim writer As New BarcodeWriterPixelData With {
    .Format = BarcodeFormat.ITF,
    .Options = New EncodingOptions With {.Height = 60, .Width = 420, .Margin = 2, .PureBarcode = True}
}
Dim pixelData = writer.Write(codigoBarras44)

Document.Create(Sub(c)
    c.Page(Sub(p)
        p.Size(PageSizes.A4)
        p.Margin(20)
        p.Content().Column(Sub(col)
            col.Item().Text($"Linha Digitável: {linhaDigitavel}").Bold()
            col.Item().Image(qrBytes)
        End Sub)
    End Sub)
End Sub).GeneratePdf("fatura-hibrida.pdf")
```

### 3.9. Delphi (`ACBrBoleto` + `TDelphiZXingQRCode` + `FastReport` / `FortesReport`)
```pascal
// Usando ACBrBoleto (suporte nativo a Boleto Híbrido / Pix via API dos bancos)
ACBrBoleto1.ACBrBoletoFC := ACBrBoletoFCFR1; // FastReport ou ACBrBoletoFCLazReport / Fortes
with ACBrBoleto1.CriarTituloNaLista do
begin
  NossoNumero     := '0000012345';
  Vencimento      := EncodeDate(2026, 12, 20);
  ValorDocumento  := 150.00;
  // Após registro via WebService (PIX/API), o campo QrCode.emv recebe o BR Code:
  QrCode.emv      := PixCopiaECola;
end;
ACBrBoleto1.GerarPDF; // Gera o PDF único com Código de Barras ITF-25 + QR Code Pix
```
