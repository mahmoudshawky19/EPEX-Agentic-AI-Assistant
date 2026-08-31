using System;
using System.Collections.Generic;
using System.Text;

namespace Domain.Entities
{
    public class Conversation
    {
        public int Id { get; set; }

        public string UserId { get; set; } = null!;

        public string? Title { get; set; }

        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;

        public ICollection<Message> Messages { get; set; }
            = new List<Message>();
    }
}
