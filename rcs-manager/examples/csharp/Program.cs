using System;
using System.Net.Http;
using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;
using System.Threading.Tasks;

class Program
{
    static async Task<int> Main(string[] args)
    {
        var agentId = Environment.GetEnvironmentVariable("RBM_AGENT_ID");
        var token = Environment.GetEnvironmentVariable("RBM_ACCESS_TOKEN");
        var phone = args.Length > 0 ? args[0] : "+5551999999999";

        if (string.IsNullOrWhiteSpace(agentId) || string.IsNullOrWhiteSpace(token))
        {
            Console.Error.WriteLine("Defina RBM_AGENT_ID e RBM_ACCESS_TOKEN no ambiente.");
            return 1;
        }

        using var http = new HttpClient { Timeout = TimeSpan.FromSeconds(20) };
        http.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", token);

        var encodedPhone = Uri.EscapeDataString(phone);
        var capUrl = $"https://rcsbusinessmessaging.googleapis.com/v1/phones/{encodedPhone}/capabilities?requestId={Guid.NewGuid()}&agentId={Uri.EscapeDataString(agentId)}";
        var capRes = await http.GetAsync(capUrl);
        var capJson = await capRes.Content.ReadAsStringAsync();

        var rbmEnabled = false;
        if (capRes.IsSuccessStatusCode && !string.IsNullOrWhiteSpace(capJson))
        {
            try
            {
                using var doc = JsonDocument.Parse(capJson);
                if (doc.RootElement.TryGetProperty("rbmEnabled", out var enabled) && enabled.ValueKind == JsonValueKind.True)
                {
                    rbmEnabled = true;
                }
            }
            catch (JsonException) { /* fallback abaixo */ }
        }

        if (!rbmEnabled)
        {
            Console.WriteLine($"Aparelho {phone} sem RCS ativo (HTTP {(int)capRes.StatusCode}). Acionar fallback SMS.");
            return 0;
        }

        var msgUrl = $"https://rcsbusinessmessaging.googleapis.com/v1/phones/{encodedPhone}/agentMessages?messageId={Guid.NewGuid()}&agentId={Uri.EscapeDataString(agentId)}";
        var payload = new
        {
            contentMessage = new
            {
                text = "Olá! Seu boleto venceu hoje. Deseja receber o código Pix?",
                suggestions = new object[]
                {
                    new { reply = new { text = "Gerar Pix", postbackData = "GENERATE_PIX" } },
                    new { reply = new { text = "Já paguei", postbackData = "ALREADY_PAID" } }
                }
            }
        };

        using var content = new StringContent(JsonSerializer.Serialize(payload), Encoding.UTF8, "application/json");
        var sendRes = await http.PostAsync(msgUrl, content);
        Console.WriteLine($"HTTP {(int)sendRes.StatusCode}");
        Console.WriteLine(await sendRes.Content.ReadAsStringAsync());
        return sendRes.IsSuccessStatusCode ? 0 : 1;
    }
}
