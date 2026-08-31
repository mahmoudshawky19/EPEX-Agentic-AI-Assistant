using Application.Interfaces;
using System;
using System.Collections.Generic;
using System.Net.Http.Json;
using System.Text;

namespace Infrastructure.AI
{
    public class AgentService : IAgentService
    {
        private readonly HttpClient _httpClient;

        public AgentService(HttpClient httpClient)
        {
            _httpClient = httpClient;
        }

        public async Task<string> SendMessageAsync(
            string message,
            CancellationToken cancellationToken = default)
        {
            var request = new
            {
                message
            };

            var response = await _httpClient.PostAsJsonAsync(
                "/chat",
                request,
                cancellationToken);

            response.EnsureSuccessStatusCode();

            var result =
                await response.Content.ReadFromJsonAsync<AgentResponse>(
                    cancellationToken: cancellationToken);

            return result?.Response ?? string.Empty;
        }

        private class AgentResponse
        {
            public string Response { get; set; } = string.Empty;
        }
    }
}
