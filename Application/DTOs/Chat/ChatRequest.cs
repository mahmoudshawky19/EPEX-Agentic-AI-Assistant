using System;
using System.Collections.Generic;
using System.Text;

namespace Application.DTOs.Chat
{
    public class ChatRequest
    {
        public int? ConversationId { get; set; }

        public string Message { get; set; } = null!;
    }
}
