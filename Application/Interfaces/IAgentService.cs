using System;
using System.Collections.Generic;
using System.Text;

namespace Application.Interfaces
{
    public interface IAgentService
    {
        Task<string> SendMessageAsync(
            string message,
            CancellationToken cancellationToken = default);
    }
}
